#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvItemIdItemStatusFailDTO(AlipayModel):
    desc: Optional[str] = None
    isv_item_id: Optional[str] = None
