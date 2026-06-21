#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractProcessDeleteModel(AlipayModel):
    batch_no: Optional[str] = None
    flow_ids: Optional[str] = None
    sign_platform_code: Optional[str] = None
