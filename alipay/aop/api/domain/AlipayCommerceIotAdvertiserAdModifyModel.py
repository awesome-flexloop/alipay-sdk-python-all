#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotAdvertiserAdModifyModel(AlipayModel):
    delete_sn_list: Optional[str] = None
    id: Optional[str] = None
