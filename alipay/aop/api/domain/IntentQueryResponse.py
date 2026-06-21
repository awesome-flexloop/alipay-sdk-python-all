#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntentQueryResponse(AlipayModel):
    request_id: Optional[str] = None
    result_code: Optional[str] = None
    result_json: Optional[str] = None
    result_msg: Optional[str] = None
    success: Optional[str] = None
