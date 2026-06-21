#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardQuickServiceDTO import CardQuickServiceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCardTemplateModifyModel(AlipayModel):
    background_url: Optional[str] = None
    banner_image_url: Optional[str] = None
    banner_url: Optional[str] = None
    code_type: Optional[str] = None
    date_type: Optional[str] = None
    description: Optional[str] = None
    logo_url: Optional[str] = None
    need_balance: Optional[str] = None
    need_level: Optional[str] = None
    need_point: Optional[str] = None
    point_display_name: Optional[str] = None
    private_card_page_url: Optional[str] = None
    quick_services: Optional[List[CardQuickServiceDTO]] = None
    service_phone: Optional[str] = None
    sub_title: Optional[str] = None
    template_id: Optional[str] = None
    title: Optional[str] = None
