#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdProductModifyModel(AlipayModel):
    alipay_oid: Optional[str] = None
    alipay_pid: Optional[str] = None
    biz_token: Optional[str] = None
    entity_type: Optional[str] = None
    out_id: Optional[str] = None
    source: Optional[str] = None
    source_status: Optional[str] = None
