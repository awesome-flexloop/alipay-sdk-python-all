#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditGuaranteeContractSignModel(AlipayModel):
    alipay_id: Optional[str] = None
    havana_id: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
