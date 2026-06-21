#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateVersionDTO(AlipayModel):
    approve_url: Optional[str] = None
    description: Optional[str] = None
    edit_address: Optional[str] = None
    file_address: Optional[str] = None
    file_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    html_file_address: Optional[str] = None
    id: Optional[str] = None
    pdf_address: Optional[str] = None
    pdf_presigned_url: Optional[str] = None
    preview_address: Optional[str] = None
    preview_presigned_url: Optional[str] = None
    publish_time: Optional[str] = None
    status: Optional[str] = None
    template_code: Optional[str] = None
    template_lib_code: Optional[str] = None
    template_name: Optional[str] = None
    version_no: Optional[str] = None
    voucher_id: Optional[str] = None
