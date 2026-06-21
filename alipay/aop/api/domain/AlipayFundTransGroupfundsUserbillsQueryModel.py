#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransGroupfundsUserbillsQueryModel(AlipayModel):
    batch_nos: Optional[str] = None
    current_user_id: Optional[str] = None
