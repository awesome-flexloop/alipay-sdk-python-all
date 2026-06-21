#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrhealthKdysPersoninfoQueryModel(AlipayModel):
    data_key: Optional[str] = None
    no_login_code: Optional[str] = None
