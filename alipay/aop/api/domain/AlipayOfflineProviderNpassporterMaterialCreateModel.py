#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNpassporterMaterialCreateModel(AlipayModel):
    activity_code: Optional[str] = None
    coil_no_list: Optional[str] = None
    solution_code: Optional[str] = None
