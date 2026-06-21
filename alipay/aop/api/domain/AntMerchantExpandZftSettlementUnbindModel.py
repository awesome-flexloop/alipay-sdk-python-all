#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandZftSettlementUnbindModel(AlipayModel):
    alipay_logon_id: Optional[str] = None
    card_alias_no: Optional[str] = None
    smid: Optional[str] = None
