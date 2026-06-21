#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TemplateEvoucherDTO import TemplateEvoucherDTO
from alipay.aop.api.domain.TemplateFileDTO import TemplateFileDTO
from alipay.aop.api.domain.TemplateImageDTO import TemplateImageDTO
from alipay.aop.api.domain.TemplateMerchantDTO import TemplateMerchantDTO
from alipay.aop.api.domain.TemplatePlatformDTO import TemplatePlatformDTO
from alipay.aop.api.domain.TemplateStyleDTO import TemplateStyleDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPassTemplateModifyModel(AlipayModel):
    evoucher_info: Optional[TemplateEvoucherDTO] = None
    file_info: Optional[TemplateFileDTO] = None
    image: Optional[TemplateImageDTO] = None
    merchant: Optional[TemplateMerchantDTO] = None
    platform: Optional[TemplatePlatformDTO] = None
    style: Optional[TemplateStyleDTO] = None
    template_id: Optional[str] = None
