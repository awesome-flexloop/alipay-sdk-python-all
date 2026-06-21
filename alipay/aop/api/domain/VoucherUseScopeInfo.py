#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseScopeInfo(AlipayModel):
    app_id_list: Optional[str] = None
    pid_list: Optional[str] = None
    shop_id_list: Optional[str] = None
