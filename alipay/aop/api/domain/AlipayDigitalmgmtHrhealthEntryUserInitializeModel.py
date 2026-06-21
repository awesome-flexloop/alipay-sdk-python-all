#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrhealthEntryUserInitializeModel(AlipayModel):
    account: Optional[str] = None
    data_key: Optional[str] = None
    form_no: Optional[str] = None
    password: Optional[str] = None
