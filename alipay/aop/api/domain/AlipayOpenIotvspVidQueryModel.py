#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspVidQueryModel(AlipayModel):
    isv_pid: Optional[str] = None
    open_id: Optional[str] = None
    org_out_id: Optional[str] = None
    uid: Optional[str] = None
