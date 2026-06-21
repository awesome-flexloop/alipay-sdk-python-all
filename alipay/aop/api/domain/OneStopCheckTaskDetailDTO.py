#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CheckPointVO import CheckPointVO
from alipay.aop.api.domain.SlmAppInfo import SlmAppInfo
from alipay.aop.api.domain.SlmArtifactInfo import SlmArtifactInfo
from alipay.aop.api.domain.SlmCaseErrorInfo import SlmCaseErrorInfo
from alipay.aop.api.domain.SlmDeviceInfo import SlmDeviceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OneStopCheckTaskDetailDTO(AlipayModel):
    app_info: Optional[SlmAppInfo] = None
    auto_screen_cap: Optional[str] = None
    case_ame: Optional[str] = None
    case_desc: Optional[str] = None
    check_points: Optional[List[CheckPointVO]] = None
    custom_log: Optional[str] = None
    custom_screen_caps: Optional[List[SlmArtifactInfo]] = None
    end_time: Optional[str] = None
    error_info: Optional[SlmCaseErrorInfo] = None
    model: Optional[SlmDeviceInfo] = None
    result: Optional[str] = None
    screenshot_list: Optional[List[SlmArtifactInfo]] = None
    start_time: Optional[str] = None
    task_id: Optional[str] = None
