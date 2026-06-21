#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IdTypeTestComplexParam import IdTypeTestComplexParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppIdtypetestallOpenidbizmockBatchqueryModel(AlipayModel):
    extra_param_input: Optional[str] = None
    id_type: Optional[str] = None
    id_type_list: Optional[str] = None
    id_type_test_complex_param: Optional[IdTypeTestComplexParam] = None
    id_type_test_complex_param_list: Optional[List[IdTypeTestComplexParam]] = None
    open_id: Optional[str] = None
    open_id_list: Optional[str] = None
    user_id: Optional[str] = None
    user_id_list: Optional[str] = None
