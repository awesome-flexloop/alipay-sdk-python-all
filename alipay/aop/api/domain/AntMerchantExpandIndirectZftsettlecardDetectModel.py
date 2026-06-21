#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftsettlecardDetectModel(AlipayModel):
    account_holder_name: Optional[str] = None
    account_no: Optional[str] = None
    card_alias_no: Optional[str] = None
    smid: Optional[str] = None
