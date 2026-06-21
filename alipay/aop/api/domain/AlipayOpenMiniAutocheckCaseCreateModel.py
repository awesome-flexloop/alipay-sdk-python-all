#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UseCaseStepInfo import UseCaseStepInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAutocheckCaseCreateModel(AlipayModel):
    biz_line_name: Optional[str] = None
    case_app_type: Optional[str] = None
    case_ids: Optional[str] = None
    case_intro: Optional[str] = None
    case_name: Optional[str] = None
    case_step_models: Optional[List[UseCaseStepInfo]] = None
    creator: Optional[str] = None
    ext_info: Optional[str] = None
    time_out: Optional[str] = None
    use_case_exe_map: Optional[str] = None
    use_case_type: Optional[str] = None
