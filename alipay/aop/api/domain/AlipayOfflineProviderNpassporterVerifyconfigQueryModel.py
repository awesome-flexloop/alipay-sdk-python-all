#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterVerifyconfigQueryModel(AlipayModel):
    activity_code: Optional[str] = None
    solution_code: Optional[str] = None
    verify_config_id: Optional[str] = None
