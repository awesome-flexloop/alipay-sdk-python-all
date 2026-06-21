#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActionProperty import ActionProperty
from alipay.aop.api.domain.MaterialUnit import MaterialUnit
from alipay.aop.api.domain.OuterAttachment import OuterAttachment
from alipay.aop.api.domain.ThirdTrackUrlUnit import ThirdTrackUrlUnit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdCreativeCreateormodifyModel(AlipayModel):
    action_property_list: Optional[List[ActionProperty]] = None
    action_type: Optional[str] = None
    action_url: Optional[str] = None
    attachment_list: Optional[List[OuterAttachment]] = None
    batch_tag: Optional[str] = None
    biz_token: Optional[str] = None
    click_track_url: Optional[str] = None
    creative_outer_id: Optional[str] = None
    deal_id: Optional[str] = None
    deal_type: Optional[str] = None
    extend_info: Optional[str] = None
    group_outer_id: Optional[str] = None
    impression_track_url: Optional[str] = None
    lbs_list: Optional[str] = None
    material_list: Optional[List[MaterialUnit]] = None
    name: Optional[str] = None
    order_outer_id: Optional[str] = None
    profile_id: Optional[str] = None
    region_list: Optional[str] = None
    rta_id: Optional[str] = None
    status: Optional[str] = None
    store_id: Optional[str] = None
    target_app_id: Optional[str] = None
    target_url: Optional[str] = None
    template_id: Optional[str] = None
    third_track_url_list: Optional[List[ThirdTrackUrlUnit]] = None
