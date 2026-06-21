#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditUserProfileSendModel(AlipayModel):
    biz_no: Optional[str] = None
    item_key: Optional[str] = None
    out_biz_no: Optional[str] = None
    params: Optional[str] = None
    status: Optional[str] = None
