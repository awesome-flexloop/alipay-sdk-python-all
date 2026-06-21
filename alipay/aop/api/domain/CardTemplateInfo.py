#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardTemplateSaleInfo import CardTemplateSaleInfo
from alipay.aop.api.domain.CardTemplateUseInfo import CardTemplateUseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardTemplateInfo(AlipayModel):
    card_template_id: Optional[str] = None
    card_template_name: Optional[str] = None
    card_template_status: Optional[str] = None
    category_id: Optional[str] = None
    image_id_list: Optional[str] = None
    image_url_list: Optional[str] = None
    industry_solution_type: Optional[str] = None
    out_card_id: Optional[str] = None
    owner: Optional[str] = None
    sale_info: Optional[CardTemplateSaleInfo] = None
    use_info: Optional[CardTemplateUseInfo] = None
