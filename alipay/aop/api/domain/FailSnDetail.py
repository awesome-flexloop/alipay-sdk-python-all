#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FailSnDetail(AlipayModel):
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    route_url: Optional[str] = None
    status: Optional[str] = None
    tag_id: Optional[str] = None
    tag_sn: Optional[str] = None
