#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoiInfoVo(AlipayModel):
    address: Optional[str] = None
    audio_text: Optional[str] = None
    audio_url: Optional[str] = None
    avatar: Optional[str] = None
    buy_url: Optional[str] = None
    comfort_level: Optional[str] = None
    description: Optional[str] = None
    distance: Optional[str] = None
    historical_curiosities: Optional[str] = None
    img_list: Optional[str] = None
    introduction: Optional[str] = None
    item_id: Optional[str] = None
    latitude: Optional[str] = None
    line_type: Optional[str] = None
    longitude: Optional[str] = None
    meters: Optional[str] = None
    photo_suggest_image_list: Optional[str] = None
    photo_suggest_text: Optional[str] = None
    poi_type: Optional[str] = None
    polyline: Optional[str] = None
    related_merchant_list: Optional[str] = None
    related_ticket_list: Optional[str] = None
    tags: Optional[str] = None
    title: Optional[str] = None
    travel_distance: Optional[str] = None
    travel_duration: Optional[str] = None
