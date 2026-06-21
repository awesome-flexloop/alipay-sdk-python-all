#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LandingTypeDto import LandingTypeDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceEntity(AlipayModel):
    service_entity_app_id: Optional[str] = None
    service_entity_app_name: Optional[str] = None
    service_entity_app_url: Optional[str] = None
    service_entity_desc: Optional[str] = None
    service_entity_landing_page: Optional[List[LandingTypeDto]] = None
    service_entity_name: Optional[str] = None
    service_entity_no: Optional[str] = None
    service_entity_out_id: Optional[str] = None
    service_entity_out_source: Optional[str] = None
    service_entity_picture: Optional[str] = None
    service_entity_picture_list: Optional[str] = None
    service_entity_target_url: Optional[str] = None
    service_entity_target_url_snd: Optional[str] = None
    service_entity_type: Optional[str] = None
    service_entity_video_list: Optional[str] = None
    service_entity_white_picture: Optional[str] = None
