#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenUserDTO(AlipayModel):
    address: Optional[str] = None
    id_card_name: Optional[str] = None
    id_card_no: Optional[str] = None
    id_card_type: Optional[str] = None
    open_id: Optional[str] = None
    phone: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
    user_type: Optional[str] = None
