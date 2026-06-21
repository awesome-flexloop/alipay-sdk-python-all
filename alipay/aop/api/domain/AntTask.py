#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ComponentId import ComponentId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntTask(AlipayModel):
    activity_id: Optional[str] = None
    actual_work_id: Optional[str] = None
    app_key: Optional[str] = None
    approve_enabled: Optional[str] = None
    assignee_work_id: Optional[str] = None
    body: Optional[str] = None
    component_id: Optional[ComponentId] = None
    create_time: Optional[str] = None
    creator_work_id: Optional[str] = None
    dept_id: Optional[str] = None
    end_time: Optional[str] = None
    finished_time: Optional[str] = None
    id: Optional[str] = None
    index_1: Optional[str] = None
    index_2: Optional[str] = None
    index_3: Optional[str] = None
    index_4: Optional[str] = None
    internal_package_id: Optional[str] = None
    last_update_time: Optional[str] = None
    main_task_id: Optional[str] = None
    mobile_url: Optional[str] = None
    original_work_id: Optional[str] = None
    overdue_send_next_time: Optional[str] = None
    overdue_time: Optional[str] = None
    owner: Optional[str] = None
    package_id: Optional[str] = None
    parent_package_id: Optional[str] = None
    process_code: Optional[str] = None
    proxy_task_id_list: Optional[str] = None
    quick_approval: Optional[str] = None
    real_mobile_url: Optional[str] = None
    send_card: Optional[str] = None
    send_count: Optional[str] = None
    source_id: Optional[str] = None
    source_name: Optional[str] = None
    source_name_en: Optional[str] = None
    start_time: Optional[str] = None
    subject: Optional[str] = None
    subject_en: Optional[str] = None
    system_type: Optional[str] = None
    task_id: Optional[str] = None
    task_status: Optional[str] = None
    task_type: Optional[str] = None
    top_time: Optional[str] = None
    urge_num: Optional[str] = None
    url: Optional[str] = None
