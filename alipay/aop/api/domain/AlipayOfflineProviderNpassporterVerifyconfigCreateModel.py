#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthorizationPageConfig import AuthorizationPageConfig
from alipay.aop.api.domain.CommonPageConfig import CommonPageConfig
from alipay.aop.api.domain.ResultPageConfig import ResultPageConfig
from alipay.aop.api.domain.SolutionConfig import SolutionConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterVerifyconfigCreateModel(AlipayModel):
    activity_code: Optional[str] = None
    authorization_page_config: Optional[AuthorizationPageConfig] = None
    common_page_config: Optional[CommonPageConfig] = None
    location_url: Optional[str] = None
    out_biz_id: Optional[str] = None
    result_page_config: Optional[ResultPageConfig] = None
    solution_code: Optional[str] = None
    solution_config: Optional[SolutionConfig] = None
    verify_app_id: Optional[str] = None
    verify_pid: Optional[str] = None
    verify_result_page_source: Optional[str] = None
