#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishDictionary(AlipayModel):
    create_user: Optional[str] = None
    dictionary_id: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_id: Optional[str] = None
    name: Optional[str] = None
    status: Optional[str] = None
    update_user: Optional[str] = None
