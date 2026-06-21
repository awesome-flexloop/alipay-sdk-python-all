#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotvspUserwithlabelCreateModel(AlipayModel):
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    component_out_id: Optional[str] = None
    ext: Optional[str] = None
    isv_pid: Optional[str] = None
    label_out_no: Optional[str] = None
    org_out_id: Optional[str] = None
    phone: Optional[str] = None
