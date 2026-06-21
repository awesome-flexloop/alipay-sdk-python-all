#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAipaySubscribeTimesSaveModel(AlipayModel):
    channel: Optional[str] = None
    out_request_no: Optional[str] = None
    plan_id: Optional[str] = None
    use_times: Optional[str] = None
    uuid: Optional[str] = None
