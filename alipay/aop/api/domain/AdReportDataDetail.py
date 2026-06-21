#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AdReportConversionDataDetail import AdReportConversionDataDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdReportDataDetail(AlipayModel):
    action_point: Optional[str] = None
    action_point_id: Optional[str] = None
    agent_alipay_account: Optional[str] = None
    agent_name: Optional[str] = None
    avg_conv_cost: Optional[str] = None
    biz_date: Optional[str] = None
    click: Optional[str] = None
    click_rate: Optional[str] = None
    conv_result: Optional[str] = None
    conversion_data_list: Optional[List[AdReportConversionDataDetail]] = None
    cost: Optional[str] = None
    cost_format: Optional[str] = None
    cpc: Optional[str] = None
    cpm: Optional[str] = None
    creative_id: Optional[str] = None
    creative_name: Optional[str] = None
    cvr: Optional[str] = None
    data_id: Optional[str] = None
    group_id: Optional[str] = None
    group_name: Optional[str] = None
    impression: Optional[str] = None
    main_picture_height: Optional[str] = None
    main_picture_id: Optional[str] = None
    main_picture_name: Optional[str] = None
    main_picture_url: Optional[str] = None
    main_picture_width: Optional[str] = None
    main_title: Optional[str] = None
    main_title_id: Optional[str] = None
    main_video_height: Optional[str] = None
    main_video_id: Optional[str] = None
    main_video_name: Optional[str] = None
    main_video_url: Optional[str] = None
    main_video_width: Optional[str] = None
    market_target_name: Optional[str] = None
    order_id: Optional[str] = None
    order_name: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    principal_alipay_account: Optional[str] = None
    principal_name: Optional[str] = None
    principal_pid: Optional[str] = None
    scene_name: Optional[str] = None
    sub_title: Optional[str] = None
    sub_title_id: Optional[str] = None
