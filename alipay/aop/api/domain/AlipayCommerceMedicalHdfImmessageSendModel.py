#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfImmessageSendModel(AlipayModel):
    action: Optional[str] = None
    app_msg_id: Optional[str] = None
    app_version: Optional[str] = None
    business: Optional[str] = None
    business_type: Optional[str] = None
    device: Optional[str] = None
    device_key: Optional[str] = None
    from_connection_id: Optional[str] = None
    from_source_id: Optional[str] = None
    from_source_type: Optional[str] = None
    method_action: Optional[str] = None
    msg_body: Optional[str] = None
    msg_id: Optional[str] = None
    need_xss: Optional[str] = None
    sdk_version: Optional[str] = None
    to_detail_id_list: Optional[str] = None
    to_source_id: Optional[str] = None
    to_source_type: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
