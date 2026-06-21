#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EntryHealthPersonInfo(AlipayModel):
    form_no: Optional[str] = None
    user_type: Optional[str] = None
