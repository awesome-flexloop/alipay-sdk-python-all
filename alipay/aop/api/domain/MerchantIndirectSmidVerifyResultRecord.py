#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantIndirectSmidVerifyResultRecord(AlipayModel):
    org_id: Optional[str] = None
    smid: Optional[str] = None
    source_id: Optional[str] = None
    verifiy_failed_msg: Optional[str] = None
    verifiy_result: Optional[str] = None
