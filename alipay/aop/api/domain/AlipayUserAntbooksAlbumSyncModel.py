#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlbumExtInfo import AlbumExtInfo
from alipay.aop.api.domain.AlbumPopularityInfo import AlbumPopularityInfo
from alipay.aop.api.domain.AlbumPriceInfo import AlbumPriceInfo
from alipay.aop.api.domain.AlbumPromoInfo import AlbumPromoInfo
from alipay.aop.api.domain.AlbumSoundInfo import AlbumSoundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntbooksAlbumSyncModel(AlipayModel):
    album_duration: Optional[str] = None
    album_finished: Optional[str] = None
    album_free: Optional[str] = None
    album_id: Optional[str] = None
    album_show_ad: Optional[str] = None
    announcer: Optional[str] = None
    author: Optional[str] = None
    brief: Optional[str] = None
    category_list: Optional[str] = None
    copyright_type: Optional[str] = None
    cover_url: Optional[str] = None
    cover_url_big: Optional[str] = None
    cover_url_middle: Optional[str] = None
    cover_url_small: Optional[str] = None
    create_time: Optional[str] = None
    ext_info_list: Optional[List[AlbumExtInfo]] = None
    name: Optional[str] = None
    operate_type: Optional[str] = None
    popularity_info: Optional[AlbumPopularityInfo] = None
    price_info: Optional[AlbumPriceInfo] = None
    promo_info: Optional[AlbumPromoInfo] = None
    recommend_reason: Optional[str] = None
    sound_list: Optional[List[AlbumSoundInfo]] = None
    tags: Optional[str] = None
    target_crowd_tags: Optional[str] = None
    update_time: Optional[str] = None
