#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TemplateBannerDTO import TemplateBannerDTO
from alipay.aop.api.domain.TemplateEInfoUnitDTO import TemplateEInfoUnitDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateEInfoDTO(AlipayModel):
    auxiliary_fields: Optional[List[TemplateEInfoUnitDTO]] = None
    available_item_ids: Optional[str] = None
    available_item_source: Optional[str] = None
    back_fields: Optional[List[TemplateEInfoUnitDTO]] = None
    banner: Optional[TemplateBannerDTO] = None
    custom_fields: Optional[List[TemplateEInfoUnitDTO]] = None
    logo_text: Optional[str] = None
    origin_price: Optional[str] = None
    pass_img: Optional[str] = None
    pass_img_ratio: Optional[str] = None
    second_logo_text: Optional[str] = None
    use_condition: Optional[str] = None
    use_limit_city: Optional[str] = None
    use_limit_desc: Optional[str] = None
    use_limit_scene: Optional[str] = None
