#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantGroupAutoreplyGroupModifyModel(AlipayModel):
    autoreply_id: Optional[str] = None
    global_valid: Optional[str] = None
    group_id_list: Optional[str] = None
