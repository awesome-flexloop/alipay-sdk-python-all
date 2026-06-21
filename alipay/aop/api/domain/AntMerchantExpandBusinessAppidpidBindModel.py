#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandBusinessAppidpidBindModel(AlipayModel):
    app_id_bind: Optional[str] = None
    pid_bind: Optional[str] = None
