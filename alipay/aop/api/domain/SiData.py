#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiData(AlipayModel):
    request_id: Optional[str] = None
    service_return_url: Optional[str] = None
    target_extend_params: Optional[str] = None
    target_idcard: Optional[str] = None
    target_idcard_type: Optional[str] = None
    target_mobile: Optional[str] = None
    target_open_id: Optional[str] = None
    target_sicard_no: Optional[str] = None
    target_user_id: Optional[str] = None
    target_user_name: Optional[str] = None
    template_data: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None
