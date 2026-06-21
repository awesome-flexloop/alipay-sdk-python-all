#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ListDetail(AlipayModel):
    extra_data: Optional[str] = None
    id_card: Optional[str] = None
    mobile: Optional[str] = None
    user_name: Optional[str] = None
