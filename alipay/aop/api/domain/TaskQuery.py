#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ComponentId import ComponentId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskQuery(AlipayModel):
    app_keys: Optional[str] = None
    approve_enabled: Optional[str] = None
    assignee_work_id: Optional[str] = None
    body: Optional[str] = None
    creator_work_id: Optional[str] = None
    direction: Optional[str] = None
    from_date: Optional[str] = None
    group_by_package: Optional[str] = None
    include_agent_task: Optional[str] = None
    index_1: Optional[str] = None
    index_2: Optional[str] = None
    index_3: Optional[str] = None
    index_4: Optional[str] = None
    is_urge: Optional[str] = None
    language: Optional[str] = None
    package_id: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    process_code: Optional[str] = None
    process_codes: Optional[str] = None
    source_id: Optional[str] = None
    source_name: Optional[str] = None
    source_name_en: Optional[str] = None
    source_name_en_list: Optional[str] = None
    source_name_list: Optional[str] = None
    subject: Optional[str] = None
    subject_en: Optional[str] = None
    system_type: Optional[str] = None
    task_category_uuid: Optional[str] = None
    task_source_query_infos: Optional[List[ComponentId]] = None
    task_status: Optional[str] = None
    task_status_list: Optional[str] = None
    to_date: Optional[str] = None
