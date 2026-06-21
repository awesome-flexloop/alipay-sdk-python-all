#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Precondition import Precondition
from alipay.aop.api.domain.ServeParamInfo import ServeParamInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UseCaseStepInfo(AlipayModel):
    method_desc: Optional[str] = None
    method_name: Optional[str] = None
    operate: Optional[str] = None
    param_info_list: Optional[List[ServeParamInfo]] = None
    precondition_list: Optional[List[Precondition]] = None
    response_data: Optional[str] = None
    step_note: Optional[str] = None
    type: Optional[str] = None
