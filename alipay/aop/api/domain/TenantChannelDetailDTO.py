#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TenantChannelDetailDTO(AlipayModel):
    channel_code: Optional[str] = None
    channel_desc: Optional[str] = None
    channel_id: Optional[str] = None
    channel_name: Optional[str] = None
    channel_status: Optional[str] = None
    channel_type: Optional[str] = None
    form_template_id: Optional[str] = None
    pic_url: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
