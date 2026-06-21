#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Params(AlipayModel):
    callback_type: Optional[str] = None
    out_string: Optional[str] = None
    provider_application_id: Optional[str] = None
    provider_id: Optional[str] = None
    regist_alipay_schema: Optional[str] = None
    regist_mode: Optional[str] = None
    template_id: Optional[str] = None
