#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeTemplateDetailRes import CreativeTemplateDetailRes
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeTemplateResp(AlipayModel):
    desc_template_detail: Optional[List[CreativeTemplateDetailRes]] = None
    material_template_detail: Optional[List[CreativeTemplateDetailRes]] = None
    template_desc: Optional[str] = None
    template_id: Optional[str] = None
    template_name: Optional[str] = None
    title_template_detail: Optional[List[CreativeTemplateDetailRes]] = None
