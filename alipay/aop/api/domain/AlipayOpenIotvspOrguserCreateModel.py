#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspOrguserCreateModel(AlipayModel):
    authorize_app_id: Optional[str] = None
    authorize_app_pid: Optional[str] = None
    biz_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    entity_id: Optional[str] = None
    entity_type: Optional[str] = None
    ext: Optional[str] = None
    isv_name: Optional[str] = None
    name: Optional[str] = None
