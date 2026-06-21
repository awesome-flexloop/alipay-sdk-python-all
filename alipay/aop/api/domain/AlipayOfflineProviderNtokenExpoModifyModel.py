#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UrlInfoList import UrlInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderNtokenExpoModifyModel(AlipayModel):
    head_img: Optional[str] = None
    logo: Optional[str] = None
    meeting_timeuuid: Optional[str] = None
    origin_token: Optional[str] = None
    package_subtitle: Optional[str] = None
    package_title: Optional[str] = None
    show_mode: Optional[str] = None
    url_info_list: Optional[List[UrlInfoList]] = None
