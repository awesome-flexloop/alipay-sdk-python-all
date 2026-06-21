#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BookPopularityInfo import BookPopularityInfo
from alipay.aop.api.domain.BookPriceInfo import BookPriceInfo
from alipay.aop.api.domain.BookPromoInfo import BookPromoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntbookcontentBookSyncModel(AlipayModel):
    author: Optional[str] = None
    book_finished: Optional[str] = None
    book_free: Optional[str] = None
    book_id: Optional[str] = None
    brief: Optional[str] = None
    category_name: Optional[str] = None
    copyright_type: Optional[str] = None
    cover_url: Optional[str] = None
    create_time: Optional[str] = None
    crowd_tag_list: Optional[str] = None
    name: Optional[str] = None
    operate_type: Optional[str] = None
    popularity_info: Optional[BookPopularityInfo] = None
    price_info: Optional[BookPriceInfo] = None
    promo_info: Optional[BookPromoInfo] = None
    recommend_reason: Optional[str] = None
    scene_list: Optional[str] = None
    sum_chapters: Optional[str] = None
    sum_words: Optional[str] = None
    tag_list: Optional[str] = None
    update_time: Optional[str] = None
