#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignCardInfo(AlipayModel):
    card_no_en: Optional[str] = None
    first_eight_card_no: Optional[str] = None
