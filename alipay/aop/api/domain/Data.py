#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Data(AlipayModel):
    alipay_open_id_list: Optional[str] = None
    alipay_user_id_list: Optional[str] = None
    open_id_list: Optional[str] = None
    user_id_list: Optional[str] = None
