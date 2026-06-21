#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetsDetailParams import AssetsDetailParams
from alipay.aop.api.domain.SubChannelList import SubChannelList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelInfo(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    asset_type_code: Optional[str] = None
    assets_detail_params: Optional[AssetsDetailParams] = None
    available_amount: Optional[str] = None
    close_error_code: Optional[str] = None
    close_error_msg: Optional[str] = None
    compatible_channel_index: Optional[str] = None
    enable: Optional[str] = None
    enough: Optional[str] = None
    inst_id: Optional[str] = None
    limit_amount: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    recommend_text: Optional[str] = None
    recommend_tip: Optional[str] = None
    signed: Optional[str] = None
    sub_channel_list: Optional[List[SubChannelList]] = None
