#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateElementLinkDTO import TemplateElementLinkDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdTemplateVersioncontentSaveModel(AlipayModel):
    direct_publish: Optional[str] = None
    emp_id: Optional[str] = None
    file_key: Optional[str] = None
    preview_address: Optional[str] = None
    source_system_id: Optional[str] = None
    template_code: Optional[str] = None
    template_element_list: Optional[List[TemplateElementLinkDTO]] = None
    tenant: Optional[str] = None
    version_no: Optional[str] = None
