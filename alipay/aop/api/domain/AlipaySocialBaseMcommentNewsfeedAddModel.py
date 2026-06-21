#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NewsfeedLabelInfo import NewsfeedLabelInfo
from alipay.aop.api.domain.NewsfeedLocationInfo import NewsfeedLocationInfo
from alipay.aop.api.domain.NewsfeedMediaGiftInfo import NewsfeedMediaGiftInfo
from alipay.aop.api.domain.NewsfeedMediaImg import NewsfeedMediaImg
from alipay.aop.api.domain.NewsfeedMediaLinkInfo import NewsfeedMediaLinkInfo
from alipay.aop.api.domain.NewsfeedMediaVideoInfo import NewsfeedMediaVideoInfo
from alipay.aop.api.domain.NewsfeedWithMeInfo import NewsfeedWithMeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseMcommentNewsfeedAddModel(AlipayModel):
    activity_address: Optional[str] = None
    activity_name: Optional[str] = None
    aid: Optional[str] = None
    biz_no: Optional[str] = None
    content: Optional[str] = None
    gift_info: Optional[NewsfeedMediaGiftInfo] = None
    img_infos: Optional[List[NewsfeedMediaImg]] = None
    label_info: Optional[NewsfeedLabelInfo] = None
    link_info: Optional[NewsfeedMediaLinkInfo] = None
    location_info: Optional[NewsfeedLocationInfo] = None
    location_name: Optional[str] = None
    location_scheme: Optional[str] = None
    scene_code: Optional[str] = None
    score: Optional[str] = None
    source: Optional[str] = None
    source_icon: Optional[str] = None
    source_name: Optional[str] = None
    spread_range: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    video_info: Optional[NewsfeedMediaVideoInfo] = None
    visible: Optional[str] = None
    visible_range: Optional[str] = None
    with_me: Optional[List[NewsfeedWithMeInfo]] = None
