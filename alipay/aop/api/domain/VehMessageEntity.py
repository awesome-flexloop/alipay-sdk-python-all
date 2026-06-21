#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehMessageEntity(AlipayModel):
    certificate_number: Optional[str] = None
    certificate_type: Optional[str] = None
    certificate_username: Optional[str] = None
    ext_info: Optional[str] = None
    mark: Optional[str] = None
    msg_template_id: Optional[str] = None
    open_id: Optional[str] = None
    out_msg_id: Optional[str] = None
    target_url: Optional[str] = None
    uid: Optional[str] = None
