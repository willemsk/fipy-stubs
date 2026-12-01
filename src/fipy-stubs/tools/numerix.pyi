import builtins
import platform as platform
import sys as sys
from collections.abc import Sequence
from types import NotImplementedType
from typing import Any, Final, TypeAlias, overload

import numpy as NUMERIX
import numpy as np
from _typeshed import Incomplete
from numpy.typing import ArrayLike
from numpy import ma as MA, newaxis as NewAxis
from numpy._core import umath as umath
from typing_extensions import Never, TypeVar

from fipy._typing import (
    AnyArray,
    AnyUnit,
    ArrayOrScalar,
    BoolArray,
    IntArray,
    NoUnit,
    Numeric,
    Operand,
    Scalar,
)
from fipy.tools import inline as inline
from fipy.tools.dimensions.physicalField import PhysicalField, PhysicalUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.coupledCellVariable import _CoupledCellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.meshVariable import MeshVariable
from fipy.variables.variable import Variable

# NumPy gives these names. FiPy does not change them, so the stub uses
# the types of NumPy.
from numpy import (
    False_ as False_,
    ScalarType as ScalarType,
    True_ as True_,
    __array_namespace_info__ as __array_namespace_info__,
    __version__ as __version__,
    amax as amax,
    amin as amin,
    angle as angle,
    any as any,
    append as append,
    apply_along_axis as apply_along_axis,
    apply_over_axes as apply_over_axes,
    arange as arange,
    argmax as argmax,
    argmin as argmin,
    argpartition as argpartition,
    argsort as argsort,
    argwhere as argwhere,
    around as around,
    array as array,
    array2string as array2string,
    array_equal as array_equal,
    array_equiv as array_equiv,
    array_repr as array_repr,
    array_split as array_split,
    array_str as array_str,
    asanyarray as asanyarray,
    asarray as asarray,
    asarray_chkfinite as asarray_chkfinite,
    ascontiguousarray as ascontiguousarray,
    asfortranarray as asfortranarray,
    asmatrix as asmatrix,
    astype as astype,
    atleast_1d as atleast_1d,
    atleast_2d as atleast_2d,
    atleast_3d as atleast_3d,
    average as average,
    bartlett as bartlett,
    base_repr as base_repr,
    binary_repr as binary_repr,
    bincount as bincount,
    blackman as blackman,
    block as block,
    bmat as bmat,
    bool as bool,
    bool_ as bool_,
    broadcast as broadcast,
    broadcast_arrays as broadcast_arrays,
    broadcast_shapes as broadcast_shapes,
    broadcast_to as broadcast_to,
    busday_count as busday_count,
    busday_offset as busday_offset,
    busdaycalendar as busdaycalendar,
    byte as byte,
    bytes_ as bytes_,
    c_ as c_,
    can_cast as can_cast,
    cdouble as cdouble,
    char as char,
    character as character,
    choose as choose,
    clip as clip,
    clongdouble as clongdouble,
    column_stack as column_stack,
    common_type as common_type,
    complex128 as complex128,
    complex256 as complex256,
    complex64 as complex64,
    complexfloating as complexfloating,
    compress as compress,
    concat as concat,
    concatenate as concatenate,
    convolve as convolve,
    copy as copy,
    copyto as copyto,
    core as core,
    corrcoef as corrcoef,
    correlate as correlate,
    count_nonzero as count_nonzero,
    cov as cov,
    cross as cross,
    csingle as csingle,
    ctypeslib as ctypeslib,
    cumprod as cumprod,
    cumsum as cumsum,
    cumulative_prod as cumulative_prod,
    cumulative_sum as cumulative_sum,
    datetime64 as datetime64,
    datetime_as_string as datetime_as_string,
    datetime_data as datetime_data,
    delete as delete,
    diag as diag,
    diag_indices as diag_indices,
    diag_indices_from as diag_indices_from,
    diagflat as diagflat,
    diagonal as diagonal,
    diff as diff,
    digitize as digitize,
    divmod as divmod,
    double as double,
    dsplit as dsplit,
    dstack as dstack,
    dtype as dtype,
    dtypes as dtypes,
    e as e,
    ediff1d as ediff1d,
    einsum as einsum,
    einsum_path as einsum_path,
    emath as emath,
    empty as empty,
    empty_like as empty_like,
    errstate as errstate,
    euler_gamma as euler_gamma,
    exceptions as exceptions,
    expand_dims as expand_dims,
    extract as extract,
    eye as eye,
    f2py as f2py,
    fft as fft,
    fill_diagonal as fill_diagonal,
    finfo as finfo,
    fix as fix,
    flatiter as flatiter,
    flatnonzero as flatnonzero,
    flexible as flexible,
    flip as flip,
    fliplr as fliplr,
    flipud as flipud,
    float128 as float128,
    float16 as float16,
    float32 as float32,
    float64 as float64,
    floating as floating,
    format_float_positional as format_float_positional,
    format_float_scientific as format_float_scientific,
    frexp as frexp,
    from_dlpack as from_dlpack,
    frombuffer as frombuffer,
    fromfile as fromfile,
    fromfunction as fromfunction,
    fromiter as fromiter,
    frompyfunc as frompyfunc,
    fromregex as fromregex,
    fromstring as fromstring,
    full as full,
    full_like as full_like,
    generic as generic,
    genfromtxt as genfromtxt,
    geomspace as geomspace,
    get_include as get_include,
    get_printoptions as get_printoptions,
    getbufsize as getbufsize,
    geterr as geterr,
    geterrcall as geterrcall,
    gradient as gradient,
    half as half,
    hamming as hamming,
    hanning as hanning,
    histogram as histogram,
    histogram2d as histogram2d,
    histogram_bin_edges as histogram_bin_edges,
    histogramdd as histogramdd,
    hsplit as hsplit,
    hstack as hstack,
    i0 as i0,
    identity as identity,
    iinfo as iinfo,
    imag as imag,
    index_exp as index_exp,
    indices as indices,
    inexact as inexact,
    inf as inf,
    info as info,
    inner as inner,
    insert as insert,
    int16 as int16,
    int32 as int32,
    int64 as int64,
    int8 as int8,
    int_ as int_,
    intc as intc,
    integer as integer,
    interp as interp,
    intersect1d as intersect1d,
    intp as intp,
    is_busday as is_busday,
    iscomplex as iscomplex,
    iscomplexobj as iscomplexobj,
    isdtype as isdtype,
    isfortran as isfortran,
    isin as isin,
    isnat as isnat,
    isneginf as isneginf,
    isposinf as isposinf,
    isreal as isreal,
    isrealobj as isrealobj,
    isscalar as isscalar,
    issubdtype as issubdtype,
    iterable as iterable,
    ix_ as ix_,
    kaiser as kaiser,
    kron as kron,
    lexsort as lexsort,
    lib as lib,
    linalg as linalg,
    linspace as linspace,
    little_endian as little_endian,
    load as load,
    loadtxt as loadtxt,
    logspace as logspace,
    long as long,
    longdouble as longdouble,
    longlong as longlong,
    ma as ma,
    mask_indices as mask_indices,
    matmul as matmul,
    matrix as matrix,
    matrix_transpose as matrix_transpose,
    matvec as matvec,
    max as max,
    may_share_memory as may_share_memory,
    mean as mean,
    median as median,
    memmap as memmap,
    meshgrid as meshgrid,
    mgrid as mgrid,
    min as min,
    min_scalar_type as min_scalar_type,
    mintypecode as mintypecode,
    modf as modf,
    moveaxis as moveaxis,
    nan as nan,
    nan_to_num as nan_to_num,
    nanargmax as nanargmax,
    nanargmin as nanargmin,
    nancumprod as nancumprod,
    nancumsum as nancumsum,
    nanmax as nanmax,
    nanmean as nanmean,
    nanmedian as nanmedian,
    nanmin as nanmin,
    nanpercentile as nanpercentile,
    nanprod as nanprod,
    nanquantile as nanquantile,
    nanstd as nanstd,
    nansum as nansum,
    nanvar as nanvar,
    ndarray as ndarray,
    ndenumerate as ndenumerate,
    ndim as ndim,
    ndindex as ndindex,
    nditer as nditer,
    nested_iters as nested_iters,
    newaxis as newaxis,
    nonzero as nonzero,
    number as number,
    object_ as object_,
    ogrid as ogrid,
    ones as ones,
    ones_like as ones_like,
    outer as outer,
    packbits as packbits,
    pad as pad,
    partition as partition,
    percentile as percentile,
    permute_dims as permute_dims,
    pi as pi,
    piecewise as piecewise,
    place as place,
    poly as poly,
    poly1d as poly1d,
    polyadd as polyadd,
    polyder as polyder,
    polydiv as polydiv,
    polyfit as polyfit,
    polyint as polyint,
    polymul as polymul,
    polynomial as polynomial,
    polysub as polysub,
    polyval as polyval,
    printoptions as printoptions,
    prod as prod,
    promote_types as promote_types,
    ptp as ptp,
    put_along_axis as put_along_axis,
    putmask as putmask,
    quantile as quantile,
    r_ as r_,
    random as random,
    ravel as ravel,
    ravel_multi_index as ravel_multi_index,
    real as real,
    real_if_close as real_if_close,
    rec as rec,
    recarray as recarray,
    record as record,
    repeat as repeat,
    require as require,
    resize as resize,
    result_type as result_type,
    roll as roll,
    rollaxis as rollaxis,
    roots as roots,
    rot90 as rot90,
    round as round,
    s_ as s_,
    save as save,
    savetxt as savetxt,
    savez as savez,
    savez_compressed as savez_compressed,
    sctypeDict as sctypeDict,
    searchsorted as searchsorted,
    select as select,
    set_printoptions as set_printoptions,
    setbufsize as setbufsize,
    setdiff1d as setdiff1d,
    seterr as seterr,
    seterrcall as seterrcall,
    setxor1d as setxor1d,
    shape as shape,
    shares_memory as shares_memory,
    short as short,
    show_config as show_config,
    show_runtime as show_runtime,
    signedinteger as signedinteger,
    sinc as sinc,
    single as single,
    size as size,
    sort as sort,
    sort_complex as sort_complex,
    split as split,
    squeeze as squeeze,
    stack as stack,
    std as std,
    str_ as str_,
    strings as strings,
    swapaxes as swapaxes,
    take_along_axis as take_along_axis,
    tensordot as tensordot,
    test as test,
    testing as testing,
    tile as tile,
    timedelta64 as timedelta64,
    trace as trace,
    transpose as transpose,
    trapezoid as trapezoid,
    tri as tri,
    tril as tril,
    tril_indices as tril_indices,
    tril_indices_from as tril_indices_from,
    trim_zeros as trim_zeros,
    triu as triu,
    triu_indices as triu_indices,
    triu_indices_from as triu_indices_from,
    typecodes as typecodes,
    typename as typename,
    typing as typing,
    ubyte as ubyte,
    ufunc as ufunc,
    uint as uint,
    uint16 as uint16,
    uint32 as uint32,
    uint64 as uint64,
    uint8 as uint8,
    uintc as uintc,
    uintp as uintp,
    ulong as ulong,
    ulonglong as ulonglong,
    union1d as union1d,
    unique as unique,
    unique_all as unique_all,
    unique_counts as unique_counts,
    unique_inverse as unique_inverse,
    unique_values as unique_values,
    unpackbits as unpackbits,
    unravel_index as unravel_index,
    unsignedinteger as unsignedinteger,
    unstack as unstack,
    unwrap as unwrap,
    ushort as ushort,
    vander as vander,
    var as var,
    vdot as vdot,
    vecdot as vecdot,
    vecmat as vecmat,
    vectorize as vectorize,
    void as void,
    vsplit as vsplit,
    vstack as vstack,
    where as where,
    zeros as zeros,
    zeros_like as zeros_like,
)

__all__ = [
    "False_",
    "L1norm",
    "L2norm",
    "LINFnorm",
    "MA",
    "NUMERIX",
    "NewAxis",
    "ScalarType",
    "True_",
    "__array_namespace_info__",
    "__version__",
    "abs",
    "absolute",
    "acos",
    "acosh",
    "add",
    "all",
    "allclose",
    "allequal",
    "amax",
    "amin",
    "angle",
    "any",
    "append",
    "apply_along_axis",
    "apply_over_axes",
    "arange",
    "arccos",
    "arccosh",
    "arcsin",
    "arcsinh",
    "arctan",
    "arctan2",
    "arctanh",
    "argmax",
    "argmin",
    "argpartition",
    "argsort",
    "argwhere",
    "around",
    "array",
    "array2string",
    "array_equal",
    "array_equiv",
    "array_repr",
    "array_split",
    "array_str",
    "asanyarray",
    "asarray",
    "asarray_chkfinite",
    "ascontiguousarray",
    "asfortranarray",
    "asin",
    "asinh",
    "asmatrix",
    "astype",
    "atan",
    "atan2",
    "atanh",
    "atleast_1d",
    "atleast_2d",
    "atleast_3d",
    "average",
    "bartlett",
    "base_repr",
    "binary_repr",
    "bincount",
    "bitwise_and",
    "bitwise_count",
    "bitwise_invert",
    "bitwise_left_shift",
    "bitwise_not",
    "bitwise_or",
    "bitwise_right_shift",
    "bitwise_xor",
    "blackman",
    "block",
    "bmat",
    "bool",
    "bool_",
    "broadcast",
    "broadcast_arrays",
    "broadcast_shapes",
    "broadcast_to",
    "busday_count",
    "busday_offset",
    "busdaycalendar",
    "byte",
    "bytes_",
    "c_",
    "can_cast",
    "cbrt",
    "cdouble",
    "ceil",
    "char",
    "character",
    "choose",
    "clip",
    "clongdouble",
    "column_stack",
    "common_type",
    "complex128",
    "complex256",
    "complex64",
    "complexfloating",
    "compress",
    "concat",
    "concatenate",
    "conj",
    "conjugate",
    "convolve",
    "copy",
    "copysign",
    "copyto",
    "core",
    "corrcoef",
    "correlate",
    "cos",
    "cosh",
    "count_nonzero",
    "cov",
    "cross",
    "csingle",
    "ctypeslib",
    "cumprod",
    "cumsum",
    "cumulative_prod",
    "cumulative_sum",
    "datetime64",
    "datetime_as_string",
    "datetime_data",
    "deg2rad",
    "degrees",
    "delete",
    "diag",
    "diag_indices",
    "diag_indices_from",
    "diagflat",
    "diagonal",
    "diff",
    "digitize",
    "divide",
    "divmod",
    "dot",
    "double",
    "dsplit",
    "dstack",
    "dtype",
    "dtypes",
    "e",
    "ediff1d",
    "einsum",
    "einsum_path",
    "emath",
    "empty",
    "empty_like",
    "equal",
    "errstate",
    "euler_gamma",
    "exceptions",
    "exp",
    "exp2",
    "expand_dims",
    "expm1",
    "extract",
    "eye",
    "f2py",
    "fabs",
    "fft",
    "fill_diagonal",
    "finfo",
    "fix",
    "flatiter",
    "flatnonzero",
    "flexible",
    "flip",
    "fliplr",
    "flipud",
    "float128",
    "float16",
    "float32",
    "float64",
    "float_power",
    "floating",
    "floor",
    "floor_divide",
    "fmax",
    "fmin",
    "fmod",
    "format_float_positional",
    "format_float_scientific",
    "frexp",
    "from_dlpack",
    "frombuffer",
    "fromfile",
    "fromfunction",
    "fromiter",
    "frompyfunc",
    "fromregex",
    "fromstring",
    "full",
    "full_like",
    "gcd",
    "generic",
    "genfromtxt",
    "geomspace",
    "getShape",
    "getUnit",
    "get_include",
    "get_printoptions",
    "getbufsize",
    "geterr",
    "geterrcall",
    "gradient",
    "greater",
    "greater_equal",
    "half",
    "hamming",
    "hanning",
    "heaviside",
    "histogram",
    "histogram2d",
    "histogram_bin_edges",
    "histogramdd",
    "hsplit",
    "hstack",
    "hypot",
    "i0",
    "identity",
    "iinfo",
    "imag",
    "index_exp",
    "indices",
    "inexact",
    "inf",
    "info",
    "inner",
    "insert",
    "int16",
    "int32",
    "int64",
    "int8",
    "int_",
    "intc",
    "integer",
    "interp",
    "intersect1d",
    "intp",
    "invert",
    "is_busday",
    "isclose",
    "iscomplex",
    "iscomplexobj",
    "isdtype",
    "isfinite",
    "isfortran",
    "isin",
    "isinf",
    "isnan",
    "isnat",
    "isneginf",
    "isposinf",
    "isreal",
    "isrealobj",
    "isscalar",
    "issubdtype",
    "iterable",
    "ix_",
    "kaiser",
    "kron",
    "lcm",
    "ldexp",
    "left_shift",
    "less",
    "less_equal",
    "lexsort",
    "lib",
    "linalg",
    "linspace",
    "little_endian",
    "load",
    "loadtxt",
    "log",
    "log10",
    "log1p",
    "log2",
    "logaddexp",
    "logaddexp2",
    "logical_and",
    "logical_not",
    "logical_or",
    "logical_xor",
    "logspace",
    "long",
    "longdouble",
    "longlong",
    "ma",
    "mask_indices",
    "matmul",
    "matrix",
    "matrix_transpose",
    "matvec",
    "max",
    "maximum",
    "may_share_memory",
    "mean",
    "median",
    "memmap",
    "meshgrid",
    "mgrid",
    "min",
    "min_scalar_type",
    "minimum",
    "mintypecode",
    "mod",
    "modf",
    "moveaxis",
    "multiply",
    "nan",
    "nan_to_num",
    "nanargmax",
    "nanargmin",
    "nancumprod",
    "nancumsum",
    "nanmax",
    "nanmean",
    "nanmedian",
    "nanmin",
    "nanpercentile",
    "nanprod",
    "nanquantile",
    "nanstd",
    "nansum",
    "nanvar",
    "ndarray",
    "ndenumerate",
    "ndim",
    "ndindex",
    "nditer",
    "nearest",
    "negative",
    "nested_iters",
    "newaxis",
    "nextafter",
    "nonzero",
    "not_equal",
    "number",
    "numpy_version",
    "object_",
    "ogrid",
    "ones",
    "ones_like",
    "outer",
    "packbits",
    "pad",
    "partition",
    "percentile",
    "permute_dims",
    "pi",
    "piecewise",
    "place",
    "poly",
    "poly1d",
    "polyadd",
    "polyder",
    "polydiv",
    "polyfit",
    "polyint",
    "polymul",
    "polynomial",
    "polysub",
    "polyval",
    "positive",
    "pow",
    "power",
    "printoptions",
    "prod",
    "promote_types",
    "ptp",
    "put",
    "put_along_axis",
    "putmask",
    "quantile",
    "r_",
    "rad2deg",
    "radians",
    "random",
    "rank",
    "ravel",
    "ravel_multi_index",
    "real",
    "real_if_close",
    "rec",
    "recarray",
    "reciprocal",
    "record",
    "remainder",
    "repeat",
    "require",
    "reshape",
    "resize",
    "result_type",
    "right_shift",
    "rint",
    "roll",
    "rollaxis",
    "roots",
    "rot90",
    "round",
    "s_",
    "save",
    "savetxt",
    "savez",
    "savez_compressed",
    "sctypeDict",
    "searchsorted",
    "select",
    "set_printoptions",
    "setbufsize",
    "setdiff1d",
    "seterr",
    "seterrcall",
    "setxor1d",
    "shape",
    "shares_memory",
    "short",
    "show_config",
    "show_runtime",
    "sign",
    "signbit",
    "signedinteger",
    "sin",
    "sinc",
    "single",
    "sinh",
    "size",
    "sort",
    "sort_complex",
    "spacing",
    "split",
    "sqrt",
    "sqrtDot",
    "square",
    "squeeze",
    "stack",
    "std",
    "str_",
    "strings",
    "subtract",
    "sum",
    "swapaxes",
    "take",
    "take_along_axis",
    "tan",
    "tanh",
    "tensordot",
    "test",
    "testing",
    "tile",
    "timedelta64",
    "tostring",
    "trace",
    "transpose",
    "trapezoid",
    "tri",
    "tril",
    "tril_indices",
    "tril_indices_from",
    "trim_zeros",
    "triu",
    "triu_indices",
    "triu_indices_from",
    "true_divide",
    "trunc",
    "typecodes",
    "typename",
    "typing",
    "ubyte",
    "ufunc",
    "uint",
    "uint16",
    "uint32",
    "uint64",
    "uint8",
    "uintc",
    "uintp",
    "ulong",
    "ulonglong",
    "union1d",
    "unique",
    "unique_all",
    "unique_counts",
    "unique_inverse",
    "unique_values",
    "unpackbits",
    "unravel_index",
    "unsignedinteger",
    "unstack",
    "unwrap",
    "ushort",
    "vander",
    "var",
    "vdot",
    "vecdot",
    "vecmat",
    "vectorize",
    "void",
    "vsplit",
    "vstack",
    "where",
    "zeros",
    "zeros_like",
]

_U = TypeVar("_U", bound=AnyUnit)

# FiPy changes the result of a NumPy ufunc with Variable.__array_wrap__. If
# the first argument is a variable, the result has the class of that
# variable. If only the second argument is a variable, these rules apply:
#
# - A plain Variable gives a Variable.
# - A CellVariable or a FaceVariable gives NotImplemented. This is a defect
#   of FiPy 4.0.3, so put the variable first.
#
# Without a variable, the result is the result of NumPy. NumPy does not
# give the dtype of these results, so the stubs cannot give it.

class _UFunc1(np.ufunc):  # type: ignore[misc]
    """A ufunc with one argument and one result, for example exp."""

    @overload
    def __call__(self, x: CellVariable[_U], /) -> CellVariable[_U]: ...
    @overload
    def __call__(self, x: FaceVariable[_U], /) -> FaceVariable[_U]: ...
    @overload
    def __call__(self, x: Variable[_U], /) -> Variable[_U]: ...
    # A PhysicalField without a unit gives a NumPy result. A scalar gives a
    # NumPy scalar.
    @overload
    def __call__(self, x: PhysicalField, /) -> PhysicalField | ArrayOrScalar: ...
    @overload
    def __call__(self, x: Scalar, /, out: None = None, **kwargs: object) -> Incomplete: ...
    @overload
    def __call__(self, x: ArrayLike, /, out: AnyArray | None = None, **kwargs: object) -> AnyArray: ...

class _UFunc1Bool(np.ufunc):  # type: ignore[misc]
    """A ufunc with one argument and a bool result, for example isnan."""

    @overload
    def __call__(self, x: CellVariable[AnyUnit], /) -> CellVariable[NoUnit]: ...
    @overload
    def __call__(self, x: FaceVariable[AnyUnit], /) -> FaceVariable[NoUnit]: ...
    @overload
    def __call__(self, x: Variable[AnyUnit], /) -> Variable[NoUnit]: ...
    @overload
    def __call__(self, x: PhysicalField, /) -> BoolArray | NUMERIX.bool_: ...
    @overload
    def __call__(self, x: Scalar, /, out: None = None, **kwargs: object) -> NUMERIX.bool_: ...  # type: ignore[overload-overlap]
    @overload
    def __call__(self, x: ArrayLike, /, out: AnyArray | None = None, **kwargs: object) -> BoolArray: ...

class _UFunc2(np.ufunc):  # type: ignore[misc]
    """A ufunc with two arguments and one result, for example maximum."""

    @overload
    def __call__(self, x1: CellVariable[NoUnit], x2: Numeric | Variable[NoUnit], /) -> CellVariable[NoUnit]: ...
    @overload
    def __call__(self, x1: CellVariable[AnyUnit], x2: Operand, /) -> CellVariable[AnyUnit]: ...  # type: ignore[overload-overlap]
    @overload
    def __call__(self, x1: FaceVariable[NoUnit], x2: Numeric | Variable[NoUnit], /) -> FaceVariable[NoUnit]: ...
    @overload
    def __call__(self, x1: FaceVariable[AnyUnit], x2: Operand, /) -> FaceVariable[AnyUnit]: ...  # type: ignore[overload-overlap]
    @overload
    def __call__(self, x1: Variable[NoUnit], x2: Numeric | Variable[NoUnit], /) -> Variable[NoUnit]: ...
    @overload
    def __call__(self, x1: Variable[AnyUnit], x2: Operand, /) -> Variable[AnyUnit]: ...
    @overload
    def __call__(self, x1: Numeric, x2: MeshVariable[AnyUnit], /) -> NotImplementedType: ...
    @overload
    def __call__(self, x1: Numeric, x2: Variable[NoUnit], /) -> Variable[NoUnit]: ...
    @overload
    def __call__(self, x1: Numeric, x2: Variable[AnyUnit], /) -> Variable[AnyUnit]: ...
    # A string such as "1 m" raises an error.
    @overload
    def __call__(self, x1: PhysicalField, x2: Numeric | PhysicalField, /) -> PhysicalField | ArrayOrScalar: ...
    @overload
    def __call__(self, x1: Numeric, x2: PhysicalField, /) -> PhysicalField | ArrayOrScalar: ...
    @overload
    def __call__(self, x1: Scalar, x2: Scalar, /, out: None = None, **kwargs: object) -> Incomplete: ...
    @overload
    def __call__(
        self, x1: ArrayLike, x2: ArrayLike, /, out: AnyArray | None = None, **kwargs: object
    ) -> AnyArray: ...

class _UFunc2Bool(np.ufunc):  # type: ignore[misc]
    """A ufunc with two arguments and a bool result, for example greater."""

    @overload
    def __call__(self, x1: CellVariable[AnyUnit], x2: Operand, /) -> CellVariable[NoUnit]: ...
    @overload
    def __call__(self, x1: FaceVariable[AnyUnit], x2: Operand, /) -> FaceVariable[NoUnit]: ...
    @overload
    def __call__(self, x1: Variable[AnyUnit], x2: Operand, /) -> Variable[NoUnit]: ...
    @overload
    def __call__(self, x1: Numeric, x2: MeshVariable[AnyUnit], /) -> NotImplementedType: ...
    @overload
    def __call__(self, x1: Numeric, x2: Variable[AnyUnit], /) -> Variable[NoUnit]: ...
    # A string such as "1 m" raises an error.
    @overload
    def __call__(self, x1: PhysicalField, x2: Numeric | PhysicalField, /) -> BoolArray | NUMERIX.bool_: ...
    @overload
    def __call__(self, x1: Numeric, x2: PhysicalField, /) -> BoolArray | NUMERIX.bool_: ...
    @overload
    def __call__(self, x1: Scalar, x2: Scalar, /, out: None = None, **kwargs: object) -> NUMERIX.bool_: ...  # type: ignore[overload-overlap]
    @overload
    def __call__(
        self, x1: ArrayLike, x2: ArrayLike, /, out: AnyArray | None = None, **kwargs: object
    ) -> BoolArray: ...

# The ufuncs of NumPy. FiPy gives a variable when an argument is a variable.
# The classes below give these types.

abs: _UFunc1
absolute: _UFunc1
acos: _UFunc1
acosh: _UFunc1
arccos: _UFunc1
arccosh: _UFunc1
arcsin: _UFunc1
arcsinh: _UFunc1
arctan: _UFunc1
arctanh: _UFunc1
asin: _UFunc1
asinh: _UFunc1
atan: _UFunc1
atanh: _UFunc1
cbrt: _UFunc1
ceil: _UFunc1
conj: _UFunc1
conjugate: _UFunc1
cos: _UFunc1
cosh: _UFunc1
deg2rad: _UFunc1
degrees: _UFunc1
exp: _UFunc1
exp2: _UFunc1
expm1: _UFunc1
fabs: _UFunc1
floor: _UFunc1
log: _UFunc1
log10: _UFunc1
log1p: _UFunc1
log2: _UFunc1
negative: _UFunc1
positive: _UFunc1
rad2deg: _UFunc1
radians: _UFunc1
reciprocal: _UFunc1
rint: _UFunc1
sign: _UFunc1
sin: _UFunc1
sinh: _UFunc1
spacing: _UFunc1
sqrt: _UFunc1
square: _UFunc1
tan: _UFunc1
tanh: _UFunc1
trunc: _UFunc1
bitwise_count: _UFunc1
bitwise_invert: _UFunc1
bitwise_not: _UFunc1
invert: _UFunc1

isfinite: _UFunc1Bool
isinf: _UFunc1Bool
isnan: _UFunc1Bool
logical_not: _UFunc1Bool
signbit: _UFunc1Bool

add: _UFunc2
arctan2: _UFunc2
atan2: _UFunc2
copysign: _UFunc2
divide: _UFunc2
float_power: _UFunc2
floor_divide: _UFunc2
fmax: _UFunc2
fmin: _UFunc2
fmod: _UFunc2
heaviside: _UFunc2
hypot: _UFunc2
ldexp: _UFunc2
logaddexp: _UFunc2
logaddexp2: _UFunc2
maximum: _UFunc2
minimum: _UFunc2
mod: _UFunc2
multiply: _UFunc2
nextafter: _UFunc2
pow: _UFunc2
power: _UFunc2
remainder: _UFunc2
subtract: _UFunc2
true_divide: _UFunc2
bitwise_and: _UFunc2
bitwise_left_shift: _UFunc2
bitwise_or: _UFunc2
bitwise_right_shift: _UFunc2
bitwise_xor: _UFunc2
gcd: _UFunc2
lcm: _UFunc2
left_shift: _UFunc2
right_shift: _UFunc2

equal: _UFunc2Bool
greater: _UFunc2Bool
greater_equal: _UFunc2Bool
less: _UFunc2Bool
less_equal: _UFunc2Bool
logical_and: _UFunc2Bool
logical_or: _UFunc2Bool
logical_xor: _UFunc2Bool
not_equal: _UFunc2Bool

__docformat__: str
arch: str
# FiPy uses 64-bit integers on 64-bit platforms.
INT_DTYPE: type[NUMERIX.int64]
py_max = builtins.max
numpy_version: str
# None for NumPy 2. False for old versions of NumPy.
copy_if_needed: bool | None

def getUnit(arr: object) -> PhysicalUnit: ...
def put(arr: AnyArray | Variable[AnyUnit] | PhysicalField, ids: Numeric, values: Operand) -> None: ...
@overload
def reshape(arr: PhysicalField, shape: Sequence[int]) -> PhysicalField: ...
@overload
def reshape(arr: Numeric, shape: Sequence[int]) -> AnyArray: ...
def getShape(arr: object) -> tuple[int, ...]: ...
def rank(a: MeshVariable[AnyUnit] | _CoupledCellVariable) -> int: ...
@overload
def sum(arr: Variable[_U], axis: int | None = 0) -> Variable[_U]: ...
@overload
def sum(arr: PhysicalField, axis: int | None = 0) -> PhysicalField: ...
# FiPy reads arr.shape, so a list or a tuple raises AttributeError. A NumPy
# scalar or a bool raises TypeError. A Python int or float is correct.
@overload
def sum(arr: np.generic | builtins.bool, axis: int | None = 0) -> Never: ...
@overload
def sum(arr: AnyArray | float, axis: int | None = 0) -> ArrayOrScalar: ...
def tostring(
    arr: Operand,
    max_line_width: int = 75,
    precision: int = 8,
    suppress_small: builtins.bool = False,
    separator: str = " ",
    array_output: int = 0,
) -> str: ...

# dot calls the dot method of a variable or a PhysicalField, so the result
# has the class of that operand.
@overload
def dot(a1: CellVariable[NoUnit], a2: Numeric | Variable[NoUnit], axis: int = 0) -> CellVariable[NoUnit]: ...
@overload
def dot(a1: FaceVariable[NoUnit], a2: Numeric | Variable[NoUnit], axis: int = 0) -> FaceVariable[NoUnit]: ...
@overload
def dot(a1: Numeric, a2: CellVariable[NoUnit], axis: int = 0) -> CellVariable[NoUnit]: ...
@overload
def dot(a1: Numeric, a2: FaceVariable[NoUnit], axis: int = 0) -> FaceVariable[NoUnit]: ...
@overload
def dot(a1: CellVariable[AnyUnit], a2: Operand, axis: int = 0) -> CellVariable[AnyUnit]: ...
@overload
def dot(a1: FaceVariable[AnyUnit], a2: Operand, axis: int = 0) -> FaceVariable[AnyUnit]: ...
@overload
def dot(a1: Numeric | str | PhysicalField, a2: CellVariable[AnyUnit], axis: int = 0) -> CellVariable[AnyUnit]: ...
@overload
def dot(a1: Numeric | str | PhysicalField, a2: FaceVariable[AnyUnit], axis: int = 0) -> FaceVariable[AnyUnit]: ...
@overload
def dot(a1: Variable[AnyUnit], a2: Operand, axis: int = 0) -> Variable[AnyUnit]: ...
@overload
def dot(a1: Numeric | str | PhysicalField, a2: Variable[AnyUnit], axis: int = 0) -> Variable[AnyUnit]: ...
@overload
def dot(a1: PhysicalField, a2: Numeric | str | PhysicalField, axis: int = 0) -> PhysicalField | ArrayOrScalar: ...
@overload
def dot(a1: Numeric, a2: Numeric, axis: int = 0) -> ArrayOrScalar: ...
_Vectors: TypeAlias = AnyArray | Sequence[Sequence[Scalar]] | Sequence[AnyArray]
@overload
def sqrtDot(a1: CellVariable[NoUnit], a2: Numeric | Variable[NoUnit]) -> CellVariable[NoUnit]: ...
@overload
def sqrtDot(a1: FaceVariable[NoUnit], a2: Numeric | Variable[NoUnit]) -> FaceVariable[NoUnit]: ...
@overload
def sqrtDot(a1: CellVariable[AnyUnit], a2: Operand) -> CellVariable[AnyUnit]: ...
@overload
def sqrtDot(a1: FaceVariable[AnyUnit], a2: Operand) -> FaceVariable[AnyUnit]: ...
@overload
def sqrtDot(a1: Variable[AnyUnit], a2: Operand) -> Variable[AnyUnit]: ...
# With a variable second, the first argument must be an array of vectors.
# A scalar or a string raises IndexError, and a PhysicalField gives an array.
@overload
def sqrtDot(a1: _Vectors, a2: CellVariable[NoUnit]) -> CellVariable[NoUnit]: ...
@overload
def sqrtDot(a1: _Vectors, a2: FaceVariable[NoUnit]) -> FaceVariable[NoUnit]: ...
@overload
def sqrtDot(a1: _Vectors, a2: CellVariable[AnyUnit]) -> CellVariable[AnyUnit]: ...
@overload
def sqrtDot(a1: _Vectors, a2: FaceVariable[AnyUnit]) -> FaceVariable[AnyUnit]: ...
@overload
def sqrtDot(a1: _Vectors, a2: Variable[AnyUnit]) -> Variable[AnyUnit]: ...
@overload
def sqrtDot(a1: Numeric, a2: Numeric) -> ArrayOrScalar: ...
def nearest(data: Numeric, points: Numeric, max_mem: float = 100000000.0) -> IntArray: ...

# A variable operand gives a variable that FiPy evaluates later.
@overload
def allequal(first: Variable[AnyUnit], second: Operand) -> Variable[NoUnit]: ...
@overload
def allequal(first: Operand, second: Variable[AnyUnit]) -> Variable[NoUnit]: ...
@overload
def allequal(first: Numeric | str | PhysicalField, second: Numeric | str | PhysicalField) -> NUMERIX.bool_: ...
@overload
def allclose(first: Variable[AnyUnit], second: Operand, rtol: float = 1e-05, atol: float = 1e-08) -> Variable[NoUnit]: ...
@overload
def allclose(first: Operand, second: Variable[AnyUnit], rtol: float = 1e-05, atol: float = 1e-08) -> Variable[NoUnit]: ...
@overload
def allclose(
    first: Numeric | str | PhysicalField, second: Numeric | str | PhysicalField, rtol: float = 1e-05, atol: float = 1e-08
) -> NUMERIX.bool_: ...
@overload
def all(a: Variable[AnyUnit], axis: int | None = None, out: None = None) -> Variable[NoUnit]: ...
@overload
def all(a: Numeric, axis: None = None, out: None = None) -> NUMERIX.bool_: ...
@overload
def all(a: Numeric, axis: int | None = None, out: AnyArray | None = None) -> NUMERIX.bool_ | AnyArray: ...
@overload
def isclose(first: CellVariable[AnyUnit], second: Operand, rtol: float = 1e-05, atol: float = 1e-08) -> CellVariable[NoUnit]: ...
@overload
def isclose(first: FaceVariable[AnyUnit], second: Operand, rtol: float = 1e-05, atol: float = 1e-08) -> FaceVariable[NoUnit]: ...
@overload
def isclose(first: Variable[AnyUnit], second: Operand, rtol: float = 1e-05, atol: float = 1e-08) -> Variable[NoUnit]: ...
@overload
def isclose(first: Numeric | str | PhysicalField, second: CellVariable[AnyUnit], rtol: float = 1e-05, atol: float = 1e-08) -> CellVariable[NoUnit]: ...
@overload
def isclose(first: Numeric | str | PhysicalField, second: FaceVariable[AnyUnit], rtol: float = 1e-05, atol: float = 1e-08) -> FaceVariable[NoUnit]: ...
@overload
def isclose(first: Numeric | str | PhysicalField, second: Variable[AnyUnit], rtol: float = 1e-05, atol: float = 1e-08) -> Variable[NoUnit]: ...
@overload
def isclose(
    first: Numeric | PhysicalField, second: Numeric | PhysicalField, rtol: float = 1e-05, atol: float = 1e-08
) -> AnyArray | NUMERIX.bool_: ...
# a must be an array, a sequence, a variable or a PhysicalField. A number
# raises TypeError. One index into a 1D array gives a NumPy scalar. The
# index can be a Python int or a NumPy integer.
_Takeable: TypeAlias = (
    AnyArray | Sequence[Scalar] | Sequence[Sequence[Scalar]] | Sequence[AnyArray] | Variable[NoUnit]
)
@overload
def take(a: PhysicalField, indices: Numeric, axis: int = 0, fill_value: float | None = None) -> PhysicalField: ...
@overload
def take(  # type: ignore[overload-overlap, unused-ignore]
    a: _Takeable, indices: int | np.integer[Any], axis: int = 0, fill_value: float | None = None
) -> ArrayOrScalar: ...
@overload
def take(a: _Takeable, indices: Numeric, axis: int = 0, fill_value: float | None = None) -> AnyArray: ...
@overload
def take(
    a: Variable[AnyUnit], indices: Numeric, axis: int = 0, fill_value: float | None = None
) -> ArrayOrScalar | PhysicalField: ...
# The norms drop the unit of a variable or a PhysicalField. L2norm squares
# arr, so a list raises TypeError.
def L1norm(arr: Numeric | PhysicalField | Variable[AnyUnit]) -> ArrayOrScalar: ...
def L2norm(arr: AnyArray | float | np.generic | PhysicalField | Variable[AnyUnit]) -> ArrayOrScalar: ...
def LINFnorm(arr: Numeric) -> ArrayOrScalar: ...
