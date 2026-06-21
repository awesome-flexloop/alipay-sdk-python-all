#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceTemplateInstanceQueryModel(AlipayModel):
    biz_business_id: Optional[str] = None
    biz_instance_id: Optional[str] = None
    need_pdf_file: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
