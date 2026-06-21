#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VerifyResultConfig import VerifyResultConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterVerifyresultinfoCreateModel(AlipayModel):
    activity_code: Optional[str] = None
    solution_code: Optional[str] = None
    verify_issue_config_list: Optional[List[VerifyResultConfig]] = None
