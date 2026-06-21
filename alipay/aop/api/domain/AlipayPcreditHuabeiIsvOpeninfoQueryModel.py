#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiIsvOpeninfoQueryModel(AlipayModel):
    out_request_no: Optional[str] = None
    smid: Optional[str] = None
    store_id: Optional[str] = None
