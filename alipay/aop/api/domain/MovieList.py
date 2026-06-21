#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MovieList(AlipayModel):
    cast: Optional[str] = None
    copy_types: Optional[str] = None
    cover: Optional[str] = None
    director: Optional[str] = None
    duration: Optional[str] = None
    film_code: Optional[str] = None
    film_name: Optional[str] = None
    id: Optional[str] = None
    is_booking: Optional[str] = None
    language: Optional[str] = None
    plan_count: Optional[str] = None
    publish_date: Optional[str] = None
    simple_word: Optional[str] = None
    type: Optional[str] = None
