#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeActionProperty import CreativeActionProperty
from alipay.aop.api.domain.CreativeMaterial import CreativeMaterial
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdcampaignCreativeCreateormodifyModel(AlipayModel):
    action_property_list: Optional[List[CreativeActionProperty]] = None
    action_type: Optional[str] = None
    ad_id: Optional[str] = None
    ad_name: Optional[str] = None
    click_track_url: Optional[str] = None
    group_id: Optional[str] = None
    impression_track_url: Optional[str] = None
    material_list: Optional[List[CreativeMaterial]] = None
    native_flag: Optional[str] = None
    permission_level: Optional[str] = None
    principal_tag: Optional[str] = None
    public_id: Optional[str] = None
    smart_switch: Optional[str] = None
    template_id: Optional[str] = None
