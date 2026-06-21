#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AttachmentExplain import AttachmentExplain
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConfigInfo(AlipayModel):
    attachment_explain: Optional[AttachmentExplain] = None
    collect_attachement: Optional[str] = None
    collect_cert_types: Optional[str] = None
    company_no: Optional[str] = None
    contract_validity: Optional[str] = None
    jump_url: Optional[str] = None
    merchant_mini_sign_url: Optional[str] = None
    notice_developer_url: Optional[str] = None
    platform_order_no: Optional[str] = None
    serial_no: Optional[str] = None
    sign_model: Optional[str] = None
