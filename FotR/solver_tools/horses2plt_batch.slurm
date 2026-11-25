#!/bin/bash
#SBATCH --job-name=horses2plt
#SBATCH --ntasks=1
#SBATCH --time=24:00:00

BIN=$1
LIST=$2

if [ -z "$BIN" ] || [ -z "$LIST" ]; then
    echo "Usage: horses2plt_batch.slurm <horses2plt> <list: one 'folder<TAB>control' per line>"
    exit 1
fi

CLUSTER=${H2P_CLUSTER:-${SLURM_CLUSTER_NAME:-}}
if [ -z "$CLUSTER" ]; then
    CLUSTER=$(awk -F= '/^ClusterName/ {print $2}' /etc/slurm/slurm.conf 2>/dev/null)
fi

type module >/dev/null 2>&1 || source /etc/profile.d/lmod.sh 2>/dev/null
module purge

case "$CLUSTER" in
    nibbler)
        module load gnu14/14.2.0
        module load openmpi5/5.0.7
        module load hdf5/1.14.6
        module load metis/5.1.0
        ;;
    *)
        module load gcc/11.2.0
        module load hdf5/gcc11.2/1.14.2
        module load openmpi/gcc11.2/4.1.6
        module load metis/gcc11.2/5.1.0
        export LD_LIBRARY_PATH=/opt/ohpc/pub/apps/hdf5/gcc11.2/1.14.2/lib:$LD_LIBRARY_PATH
        ;;
esac

if [ ! -x "$BIN" ]; then
    echo "ERROR: horses2plt not found: $BIN"
    exit 1
fi
if [ ! -f "$LIST" ]; then
    echo "ERROR: list not found: $LIST"
    exit 1
fi

NPARALLEL=${H2P_PARALLEL:-${SLURM_CPUS_PER_TASK:-1}}

echo "=================================================="
echo "horses2plt     : $BIN"
echo "List           : $LIST ($(grep -c . "$LIST") conversions)"
echo "Cluster        : ${CLUSTER:-unknown}"
echo "Host           : $(hostname)"
echo "Parallel       : $NPARALLEL"
echo "Job ID         : ${SLURM_JOB_ID:-local}"
echo "=================================================="

convert() {
    local DIR=$1 CONTROL=$2
    local LOG="${CONTROL%.*}.log"
    local HSOL TEC START
    HSOL=$(awk -F= 'tolower($1) ~ /^ *hsol file *$/ {gsub(/ /, "", $2); print $2}' "$DIR/$CONTROL")
    TEC="$DIR/${HSOL%.*}.tec"
    START=$(date +%s)
    if (cd "$DIR" && "$BIN" "$CONTROL" > "$LOG" 2>&1) && [ -s "$TEC" ]; then
        rm -f "$DIR/$LOG"
        echo "OK     $TEC ($(( $(date +%s) - START )) s, $(du -h "$TEC" | cut -f1))"
    else
        echo "ERROR  $DIR/$CONTROL (see $DIR/$LOG)"
        return 1
    fi
}
export -f convert
export BIN

tr '\t' '\n' < "$LIST" | xargs -n 2 -P "$NPARALLEL" bash -c 'convert "$1" "$2"' _
STATUS=$?

if [ $STATUS -ne 0 ]; then
    echo "Finished with errors."
    exit 1
fi
echo "Finished."
