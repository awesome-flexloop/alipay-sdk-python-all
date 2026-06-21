#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherTemplateLiteInfo(AlipayModel):
    activate_time: Optional[str] = None
    create_time: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    status: Optional[str] = None
    template_id: Optional[str] = None
    voucher_name: Optional[str] = None
