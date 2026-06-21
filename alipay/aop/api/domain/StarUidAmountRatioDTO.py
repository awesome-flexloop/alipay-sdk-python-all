#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StarUidAmountRatioDTO(AlipayModel):
    ratio: Optional[str] = None
    uid_list: Optional[str] = None
    user_open_id_list: Optional[str] = None
