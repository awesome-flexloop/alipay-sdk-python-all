#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AttachmentExplainBean import AttachmentExplainBean
from alipay.aop.api.domain.SpecifyAttachmentInfo import SpecifyAttachmentInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConfigInfoBean(AlipayModel):
    attachment_explain: Optional[AttachmentExplainBean] = None
    auto_archive: Optional[str] = None
    collect_attachement: Optional[str] = None
    company_no: Optional[str] = None
    contract_validity: Optional[str] = None
    jump_url: Optional[str] = None
    merchant_mini_sign_url: Optional[str] = None
    notice_developer_url: Optional[str] = None
    platform_order_no: Optional[str] = None
    serial_no: Optional[str] = None
    sign_model: Optional[str] = None
    specify_attachment_infos: Optional[List[SpecifyAttachmentInfo]] = None
