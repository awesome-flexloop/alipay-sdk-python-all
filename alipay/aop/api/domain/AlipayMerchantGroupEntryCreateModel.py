#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupEntryCreateModel(AlipayModel):
    external_id: Optional[str] = None
    have_business: Optional[str] = None
    jump_link: Optional[str] = None
